##### ​J1.2.586
AArch64_ChooseEIRGNonExcludedTag

##### J1.2.586 AArch64_ChooseEIRGNonExcludedTag

<div>

    // AArch64_ChooseEIRGNonExcludedTag()
    // ==================================
    // Return a tag derived from SEED and EIRGSTATE, excluding any tags in the
    // given mask.
    func AArch64_ChooseEIRGNonExcludedTag(exclude : bits(16)) => bits(4)
    begin
        assert GCR_EL1().RRND == ‘0’;
        if IsOnes(exclude) then
            return ‘0000’;
        end;
        var bins : array[[16]] of bits(4);
        var N : integer = 0;
        for i = 0 to 15 do
            if exclude[i] == ‘0’ then
                bins[[N]] = i[3:0];
                N = N + 1;
            end;
        end;
        let seed : bits(16) = RGSR_EL1().RRND0.SEED[15:0];
        var eirgstate : integer = UInt(RGSR_EL1().TAG);
        eirgstate = eirgstate + 1;
        if eirgstate >= N then
            eirgstate = 0;
        end;
        let lbin : integer = (eirgstate + (N * UInt(seed)) >> 16) MOD N;
        RGSR_EL1().TAG = eirgstate[3:0];
        let top : bit = seed[5] XOR seed[3] XOR seed[2] XOR seed[0];
        RGSR_EL1().RRND0.SEED[15:0] = top::seed[15:1];
        return bins[[lbin]];
    end;

</div>
