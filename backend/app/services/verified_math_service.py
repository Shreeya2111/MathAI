import re
from typing import Dict, List, Optional, Tuple

import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
)


TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application,)


def _clean_equation_line(line: str) -> str:
    line = line.strip()
    line = line.replace("−", "-")
    line = line.replace("^", "**")

    if ":" in line and "=" in line:
        colon_index = line.find(":")
        equals_index = line.find("=")
        if colon_index < equals_index:
            line = line[colon_index + 1 :].strip()

    line = re.sub(r"^Equation\s*\(?\d+\)?\s*", "", line, flags=re.IGNORECASE)
    line = line.strip(" .;,")

    return line


def _extract_equation_lines(problem: str) -> List[str]:
    lines = []

    for raw_line in problem.splitlines():
        line = _clean_equation_line(raw_line)

        if "=" in line:
            lines.append(line)

    return lines


def _get_variable_symbols(equation_lines: List[str]) -> Dict[str, sp.Symbol]:
    text = " ".join(equation_lines)

    variable_names = sorted(set(re.findall(r"\b[a-zA-Z]\b", text)))

    return {name: sp.Symbol(name) for name in variable_names}


def _parse_equations(problem: str) -> Tuple[List[sp.Eq], List[sp.Symbol], List[str]]:
    equation_lines = _extract_equation_lines(problem)

    if not equation_lines:
        return [], [], []

    local_dict = _get_variable_symbols(equation_lines)

    equations = []

    for line in equation_lines:
        if "=" not in line:
            continue

        left, right = line.split("=", 1)

        left_expr = parse_expr(
            left.strip(),
            local_dict=local_dict,
            transformations=TRANSFORMATIONS,
        )

        right_expr = parse_expr(
            right.strip(),
            local_dict=local_dict,
            transformations=TRANSFORMATIONS,
        )

        equations.append(sp.Eq(left_expr, right_expr))

    variables = sorted(
        list(set().union(*[eq.free_symbols for eq in equations])),
        key=lambda symbol: str(symbol),
    )

    return equations, variables, equation_lines


def _pretty_expr(expr) -> str:
    text = str(expr)
    text = text.replace("**", "^")
    text = text.replace("*", "")
    return text


def _pretty_equation(eq: sp.Eq) -> str:
    return f"{_pretty_expr(eq.lhs)} = {_pretty_expr(eq.rhs)}"


def _format_solution(solution: Dict[sp.Symbol, object]) -> str:
    parts = []

    for variable in sorted(solution.keys(), key=lambda symbol: str(symbol)):
        parts.append(f"{variable} = {_pretty_expr(solution[variable])}")

    return ", ".join(parts)


def _find_isolated_equation(equations: List[sp.Eq]) -> Optional[Tuple[sp.Symbol, object, sp.Eq]]:
    for eq in equations:
        if isinstance(eq.lhs, sp.Symbol):
            return eq.lhs, eq.rhs, eq

        if isinstance(eq.rhs, sp.Symbol):
            return eq.rhs, eq.lhs, eq

    return None


def _build_clean_linear_steps(
    equations: List[sp.Eq],
    variables: List[sp.Symbol],
    solution: Dict[sp.Symbol, object],
) -> List[str]:
    equation_text = " and ".join(_pretty_equation(eq) for eq in equations)

    steps = [
        f"We are given the equations: {equation_text}.",
    ]

    isolated_info = _find_isolated_equation(equations)

    if isolated_info and len(equations) == 2 and len(variables) == 2:
        isolated_variable, isolated_expression, isolated_equation = isolated_info

        other_equation = equations[0] if equations[1] == isolated_equation else equations[1]

        remaining_variables = [var for var in variables if var != isolated_variable]
        target_variable = remaining_variables[0]

        substituted_lhs = other_equation.lhs.subs(isolated_variable, isolated_expression)
        substituted_rhs = other_equation.rhs.subs(isolated_variable, isolated_expression)

        simplified_lhs = sp.simplify(substituted_lhs)
        simplified_rhs = sp.simplify(substituted_rhs)

        steps.extend(
            [
                f"Use {_pretty_equation(isolated_equation)} and substitute it into the other equation.",
                f"After substitution: {_pretty_expr(substituted_lhs)} = {_pretty_expr(substituted_rhs)}.",
                f"Simplify the equation: {_pretty_expr(simplified_lhs)} = {_pretty_expr(simplified_rhs)}.",
                f"Solve for {target_variable}: {target_variable} = {_pretty_expr(solution[target_variable])}.",
                f"Substitute {target_variable} = {_pretty_expr(solution[target_variable])} back into {_pretty_equation(isolated_equation)}.",
                f"This gives {isolated_variable} = {_pretty_expr(solution[isolated_variable])}.",
            ]
        )

    else:
        steps.append("Solve the system of equations using algebraic simplification.")

        for variable in sorted(solution.keys(), key=lambda symbol: str(symbol)):
            steps.append(f"The value of {variable} is {_pretty_expr(solution[variable])}.")

    verification_parts = []

    for eq in equations:
        left_value = sp.simplify(eq.lhs.subs(solution))
        right_value = sp.simplify(eq.rhs.subs(solution))
        verification_parts.append(
            f"{_pretty_expr(eq.lhs)} = {_pretty_expr(eq.rhs)} gives {_pretty_expr(left_value)} = {_pretty_expr(right_value)}"
        )

    steps.append("Verification: " + "; ".join(verification_parts) + ".")

    return steps


def repair_result_with_verified_solver(result: dict) -> dict:
    """
    Uses SymPy to verify and repair final answers for algebraic equations.
    If parsing fails, it returns the original model result.
    """

    problem = result.get("extracted_problem")

    if not problem or not isinstance(problem, str):
        return result

    try:
        equations, variables, _ = _parse_equations(problem)

        if not equations or not variables:
            return result

        solutions = sp.solve(equations, variables, dict=True)

        if not solutions:
            return result

        solution = solutions[0]

        result["final_answer"] = _format_solution(solution)
        result["step_by_step_solution"] = _build_clean_linear_steps(
            equations=equations,
            variables=variables,
            solution=solution,
        )

        result["verified_by_solver"] = True

        return result

    except Exception:
        return result