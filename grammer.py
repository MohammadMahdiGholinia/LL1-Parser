def read_grammer(file_path):
    grammer = {}
    productions = {}
    pr_num = 1
    start_symbol = None
    with open(file_path) as file:
        for line in file:
            line = line.strip()
            line = line.split("->")
            
            if len(line) == 2:
                lhs = line[0].strip()
                rhs = line[1].strip()

                rules = rhs.split("|")

                if lhs not in grammer:
                    grammer[lhs] = []

                if start_symbol is None:
                    start_symbol = lhs


                for rule in rules:
                    rule = rule.strip()
                    if rule == "#":
                        symbol = []
                    else:
                        symbol = list(rule)
                    grammer[lhs].append(symbol)
                    productions[pr_num] = lhs, symbol
                    pr_num += 1
                

        # for lhs in grammer:
        #     print(lhs, "->", grammer[lhs])
        # print(grammer)
        # print(productions)
        # print(start_symbol)
    
    return grammer, productions, start_symbol

                
                    
                    
grammer, productions, start_symbol = read_grammer(r"D:\project\LL1-Parser\input\grammar.txt")

print(grammer)
print(productions)
print(start_symbol)

