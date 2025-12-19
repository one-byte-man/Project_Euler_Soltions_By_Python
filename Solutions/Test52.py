
def main():
    x = 1
    while True:
        str_x = str(x)
        list_x = list(str_x)
        set_x = set(list_x)
        
        for i in range(2,7):
            expr = i * x
            str_expr = str(expr)
            list_expr = list(str_expr)
            set_expr = set(list_expr)
            if set_x != set_expr:
                break
            if i == 6:
                print(f"x:  {x}\n2x: {2*x}\n3x: {3*x}\n4x: {4*x}\n5x: {5*x}\n6x: {6*x}")
                return
        x += 1

if __name__ == "__main__":
    main()