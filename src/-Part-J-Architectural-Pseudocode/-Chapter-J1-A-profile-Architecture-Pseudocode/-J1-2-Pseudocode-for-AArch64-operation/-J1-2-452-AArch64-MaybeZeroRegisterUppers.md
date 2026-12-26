##### ​J1.2.452
AArch64_MaybeZeroRegisterUppers

##### J1.2.452 AArch64_MaybeZeroRegisterUppers

<div>

    // AArch64_MaybeZeroRegisterUppers()
    // =================================
    // On taking an exception to  AArch64 from AArch32, it is CONSTRAINED UNPREDICTABLE whether the top
    // 32 bits of registers visible at any lower Exception level using AArch32 are set to zero.
    func AArch64_MaybeZeroRegisterUppers()
    begin
        assert UsingAArch32();         // Always called from AArch32 state before entering AArch64 state
        var first : integer;
        var last : integer;
        var include_R15 : boolean;
        if PSTATE.EL == EL0 && !ELUsingAArch32(EL1) then
            first = 0;
            last = 14;
            include_R15 = FALSE;
        elsif PSTATE.EL IN {EL0, EL1} && EL2Enabled() && !ELUsingAArch32(EL2) then
            first = 0;
            last = 30;
            include_R15 = FALSE;
        else
            first = 0;
            last = 30;
            include_R15 = TRUE;
        end;
        for n = first to last do
            if (n != 15 || include_R15) && ConstrainUnpredictableBool(Unpredictable_ZEROUPPER) then
                _R[[n]][63:32] = Zeros{32};
            end;
        end;
        return;
    end;

</div>
