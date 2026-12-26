##### ​J1.4.336 FPMatMulAdd

##### J1.4.336 FPMatMulAdd

<div>

    // FPMatMulAdd()
    // =============
    //
    // Floating point matrix multiply and add to same precision matrix
    // result[2, 2] = addend[2, 2] + (op1[2, 2] * op2[2, 2])
    func FPMatMulAdd{N}(addend : bits(N), op1 : bits(N), op2 : bits(N),
                        esize : ESize, fpcr : FPCR_Type) => bits(N)
    begin
        assert N == esize * 2 * 2;
        var result : bits(N);
        var prod0, prod1, sum : bits(esize);
        for i = 0 to 1 do
            for j = 0 to 1 do
                sum   = addend[((2*i + j) * esize) +: esize];
                prod0 = FPMul{esize}(op1[((2*i + 0) * esize) +: esize],
                              op2[((2*j + 0) * esize) +: esize], fpcr);
                prod1 = FPMul{esize}(op1[((2*i + 1) * esize) +: esize],
                              op2[((2*j + 1) * esize) +: esize], fpcr);
                sum   = FPAdd{esize}(sum, FPAdd{esize}(prod0, prod1, fpcr), fpcr);
                result[((2*i + j) * esize) +: esize] = sum;
            end;
        end;
        return result;
    end;

</div>
