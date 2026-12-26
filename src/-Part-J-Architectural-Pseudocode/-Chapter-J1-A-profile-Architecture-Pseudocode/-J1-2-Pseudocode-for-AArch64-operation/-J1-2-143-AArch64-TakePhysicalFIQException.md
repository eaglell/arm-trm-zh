##### ​J1.2.143
AArch64_TakePhysicalFIQException

##### J1.2.143 AArch64_TakePhysicalFIQException

<div>

    // AArch64_TakePhysicalFIQException()
    // ==================================
    noreturn func AArch64_TakePhysicalFIQException()
    begin
        let route_to_el3 : boolean = EffectiveSCR_EL3_FIQ() == ‘1’;
        let route_to_el2 : boolean = (PSTATE.EL IN {EL0, EL1} && EL2Enabled() &&
                                      (HCR_EL2().TGE == ‘1’ || HCR_EL2().FMO == ‘1’));
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x100;
        let except : ExceptionRecord = ExceptionSyndrome(Exception_FIQ);
        if route_to_el3 then
            AArch64_TakeException(EL3, except, preferred_exception_return, vect_offset);
        elsif PSTATE.EL == EL2 || route_to_el2 then
            assert PSTATE.EL != EL3;
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        else
            assert PSTATE.EL IN {EL0, EL1};
            AArch64_TakeException(EL1, except, preferred_exception_return, vect_offset);
        end;
    end;

</div>
