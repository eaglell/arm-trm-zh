##### ​J1.4.307 FP8MulAddFP

##### J1.4.307 FP8MulAddFP

<div>

    // FP8MulAddFP()
    // =============
    func FP8MulAddFP{M}(addend : bits(M), op1 : bits(8), op2 : bits(8), fpcr : FPCR_Type,
                        fpmr : FPMR_Type) => bits(M)
    begin
        assert M IN {16, 32};
        let E : integer{} = 1;
        return FP8DotAddFP{M, 8}(addend, op1, op2, E, fpcr, fpmr);
    end;

</div>
