print("P | Q | AND | OR | XOR | COND | BICOND")
print("-" * 35)

for p in [1, 0]:
    for q in [1, 0]:
        # AND
        if p == 1 and q == 1:
            and_res = 1
        else:
            and_res = 0
        
        # OR
        if p == 1 or q == 1:
            or_res = 1
        else:
            or_res = 0
        
        # XOR
        if p != q:
            xor_res = 1
        else:
            xor_res = 0
        
        # Condicional (p -> q)
        if p == 0:
            cond_res = 1
        elif q == 1:
            cond_res = 1
        else:
            cond_res = 0
        
        # Bicondicional (p <-> q)
        if p == q:
            bicond_res = 1
        else:
            bicond_res = 0
        
        print(f"{p} | {q} |  {and_res}  |  {or_res} |  {xor_res}  |  {cond_res}  |   {bicond_res}")