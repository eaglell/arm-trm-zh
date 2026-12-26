##### ​J1.4.337 FPMatMulAddH

##### J1.4.337 FPMatMulAddH

<div>

    // FPMatMulAddH()
    // ==============
    // Half-precision matrix multiply and add to single-precision matrix
    // result[2, 2] = addend[2, 2] + (op1[2, 4] * op2[4, 2])
    func FPMatMulAddH{N}(addend : bits(N), op1 : bits(N), op2 : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        assert N == 128;
        let M : integer{} = 32;
        var result : bits(N);
        let isbfloat16 : boolean = FALSE;
        for i = 0 to 1 do
            for j = 0 to 1 do
                var sum : bits(M) = addend[((2*i + j) * M) +: M];
                var prod : array[[2]] of bits(M);
                for k = 0 to 1 do
                    let elt1_a : bits(M DIV 2) = op1[((4*i + 2*k + 0) * (M DIV 2)) +: (M DIV 2)];
                    let elt1_b : bits(M DIV 2) = op1[((4*i + 2*k + 1) * (M DIV 2)) +: (M DIV 2)];
                    let elt2_a : bits(M DIV 2) = op2[((4*j + 2*k + 0) * (M DIV 2)) +: (M DIV 2)];
                    let elt2_b : bits(M DIV 2) = op2[((4*j + 2*k + 1) * (M DIV 2)) +: (M DIV 2)];
                    prod[[k]] = FPDot(elt1_a, elt1_b, elt2_a, elt2_b, fpcr, isbfloat16);
                end;
                sum = FPAdd{M}(sum, FPAdd{M}(prod[[0]], prod[[1]], fpcr), fpcr);
                result[((2*i + j) * M) +: M] = sum;
            end;
        end;
        return result;
    end;

</div>
