##### ​J1.4.519 EffectiveFPCR

##### J1.4.519 EffectiveFPCR

<div>

    // EffectiveFPCR()
    // ===============
    // Returns the effective FPCR value
    func EffectiveFPCR() => FPCR_Type
    begin
        if UsingAArch32() then
            var fpcr : FPCR_Type = ZeroExtend{64}(FPSCR());
            fpcr[7:0]   = ‘00000000’;
            fpcr[31:27] = ‘00000’;
            return fpcr;
        end;
        return FPCR();
    end;

</div>
