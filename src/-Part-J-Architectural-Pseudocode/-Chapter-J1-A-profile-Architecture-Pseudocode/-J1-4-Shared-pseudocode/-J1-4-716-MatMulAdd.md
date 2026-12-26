##### ​J1.4.716 MatMulAdd

##### J1.4.716 MatMulAdd

<div>

    // MatMulAdd()
    // ===========
    //
    // Signed or unsigned 8-bit integer matrix multiply and add to 32-bit integer matrix
    // result[2, 2] = addend[2, 2] + (op1[2, 8] * op2[8, 2])
    func MatMulAdd(addend : bits(128), op1 : bits(128), op2 : bits(128), op1_unsigned : boolean,
                 op2_unsigned : boolean) => bits(128)
    begin
        var result : bits(128);
        var sum : bits(32);
        var prod : integer;
        for i = 0 to 1 do
            for j = 0 to 1 do
                sum = addend[((2*i + j) * 32) +: 32];
                for k = 0 to 7 do
                    let opelt1 : bits(8) = op1[((8*i + k) * 8) +: 8];
                    let opelt2 : bits(8) = op2[((8*j + k) * 8) +: 8];
                    let element1 : integer = if op1_unsigned then UInt(opelt1) else SInt(opelt1);
                    let element2 : integer = if op2_unsigned then UInt(opelt2) else SInt(opelt2);
                    prod = element1 * element2;
                    sum  = sum + prod;
                end;
                result[((2*i + j) * 32) +: 32] = sum;
            end;
        end;
        return result;
    end;

</div>
