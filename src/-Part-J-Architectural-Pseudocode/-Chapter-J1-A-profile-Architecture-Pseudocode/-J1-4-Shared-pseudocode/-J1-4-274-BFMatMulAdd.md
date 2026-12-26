##### ​J1.4.274 BFMatMulAdd

##### J1.4.274 BFMatMulAdd

<div>

    // BFMatMulAdd()
    // =============
    // BFloat16 matrix multiply and add to same precision matrix
    // result[2, 2] = addend[2, 2] + (op1[2, 2] * op2[2, 2])
    func BFMatMulAdd(addend : bits(64), op1 : bits(64), op2 : bits(64), fpcr : FPCR_Type) => bits(64)
    begin
        var result : bits(64);
        for i = 0 to 1 do
            for j = 0 to 1 do
                let sum : bits(16)    = addend[((2*i + j) * 16) +: 16];
                let prod0 : bits(16)  = BFMul(op1[((2*i + 0) * 16) +: 16],
                                                 op2[((2*j + 0) * 16) +: 16], fpcr);
                let prod1 : bits(16)  = BFMul(op1[((2*i + 1) * 16) +: 16],
                                                op2[((2*j + 1) * 16) +: 16], fpcr);
                result[((2*i + j) * 16) +: 16] = BFAdd{16}(sum, BFAdd{16}(prod0, prod1, fpcr), fpcr);
            end;
        end;
        return result;
    end;

</div>
