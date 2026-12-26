##### ​J1.2.139 AArch64_SPAlignmentFault

##### J1.2.139 AArch64_SPAlignmentFault

<div>

    // AArch64_SPAlignmentFault()
    // ==========================
    // Called on an unaligned stack pointer in AArch64 state.
    noreturn func AArch64_SPAlignmentFault()
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        let except : ExceptionRecord = ExceptionSyndrome(Exception_SPAlignment);
        var target_el : bits(2) = EL1;
        if UInt(PSTATE.EL) > UInt(EL1) then
            target_el = PSTATE.EL;
        elsif EL2Enabled() && HCR_EL2().TGE == ‘1’ then
            target_el = EL2;
        end;
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>
