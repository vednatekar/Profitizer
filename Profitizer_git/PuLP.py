from pulp import *
import sympy as sp



def main():
    model = LpProblem(input("Enter name of the Problem: "), get_sense())

    var = get_vars()
    
    lp_vars = {v[0]: pulp.LpVariable(*v) for v in var}

    model += get_obj(lp_vars) 
    print(model)
    for i in range(no_cons()):
        model+= get_cons(lp_vars)
    model.solve()

    print(f"The Maximised value is {value(model.objective)}.")
    for name, variable in lp_vars.items():
        print(f"{variable.varValue} {name} units have to be made.")


# Maximize or Minimize?
def get_sense():
    while True:
        sense = input("Maximize or Minimize? ").strip().lower()
        if sense in ["max", "maximize", "lpmaximize"]:
            return LpMaximize   
        elif sense in ["min", "minimize", "lpminimize"]:
            return LpMinimize   
        else:
            print("Invalid input. Please enter 'Maximize' or 'Minimize'.")


# Get number of decision variables in the problem
def no_vars():
    while True:
        try:
            no_vars = int(input("Enter the number of decision variables: "))
            return no_vars
        except ValueError:
            print("Invalid input type!")


# Get number of constraints in the problem
def no_cons():
    while True:
        try:
            no_cons = int(input("Enter the number of constraint equations: "))
            return no_cons
        except ValueError:
            print("Invalid input type!")


# Get variable data and store it in lists
def ask_bounds():
    _ = input("Do you want to enter bounds for this variable? (type u for upperbound, l for lowerbound; type both if you want to enter both upper and lower bounds)\nIf no input is given bounds will default to 0 and infinity. ").lower()
    if _ == "u":
        while True:
            try:
                return 0, float(input("Enter UpperBound: "))
            except ValueError:
                print("Enter valid Number\n")
    elif _ == "l":
        while True:
            try:
                return float(input("Enter LowerBound: ")), None
            except ValueError:
                print("Enter valid Number\n")
    elif _ == "both":
        while True:
                    try:
                        upper = float(input("Enter UpperBound: "))
                        break
                    except ValueError:
                        print("Enter valid Number\n")
        while True:
                    try:
                        lower =  float(input("Enter LowerBound: "))
                        break
                    except ValueError:
                        print("Enter valid Number\n")
        return upper, lower
    else:
        return 0, None


def get_varType():
     while True:
        _ = input("What type of variable is this? (Integer/ Continious/ Binary)").strip().capitalize()
        input_types = ["Integer", "Continious", "Binary"]
        if _ not in input_types:
            continue
        else:
            return _

        
def get_varData():
    variable = []
    name = input("Enter variable name: ")
    bounds = ask_bounds() # remember to not use append and use extend as returning two values will form a tuple
    var_type = get_varType()
    variable.append(name)
    if isinstance(bounds, (tuple, list)):
        variable.extend(bounds)
    else:
        variable.append(bounds)
    variable.append(var_type)
    return variable


def get_vars():
    variables = []
    for i in range(no_vars()):
        variables.append(get_varData())
    return(variables)


# Getting the objective function
def get_obj(lp_vars):
    while True:
        obj = input("Enter objective (e.g., 100*X + 200*Y): ").strip()
        if any(op in obj for op in ["=", "<=", ">="]):
            print("Objective cannot contain '=', '<=', or '>='.")
            continue
        try:
            # Passing {"__builtins__": None} blocks access to system functions for safety
            return eval(obj, {"__builtins__": {}}, lp_vars)
        except Exception as e:
            print(f"Invalid objective: {e}")


# Getting the constrints
def get_cons(lp_vars):
    const = input("Enter constraint (e.g., 3*Dog + 4*cat <= 60): ")
    # Convert a single '=' to '==' so Python eval treats it as an equality check
    if "=" in const and "<=" not in const and ">=" not in const and "==" not in const:
        const = const.replace("=", "==")
    return eval(const, {"__builtins__": {}}, lp_vars)



main()


