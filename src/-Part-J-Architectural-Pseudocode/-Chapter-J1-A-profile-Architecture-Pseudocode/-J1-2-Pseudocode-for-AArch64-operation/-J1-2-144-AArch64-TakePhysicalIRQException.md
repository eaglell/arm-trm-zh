##### ​J1.2.144
AArch64_TakePhysicalIRQException

##### J1.2.144 AArch64_TakePhysicalIRQException

<div>

    // AArch64_TakePhysicalIRQException()
    // ==================================
    // Take an enabled physical IRQ exception.
    noreturn func AArch64_TakePhysicalIRQException()
    begin
        let route_to_el3 : boolean = EffectiveSCR_EL3_IRQ() == ‘1’;
        let route_to_el2 : boolean = (PSTATE.EL IN {EL0, EL1} && EL2Enabled() &&
                                     (HCR_EL2().TGE == ‘1’ || HCR_EL2().IMO == ‘1’));
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x80;
        let except : ExceptionRecord = ExceptionSyndrome(Exception_IRQ);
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
