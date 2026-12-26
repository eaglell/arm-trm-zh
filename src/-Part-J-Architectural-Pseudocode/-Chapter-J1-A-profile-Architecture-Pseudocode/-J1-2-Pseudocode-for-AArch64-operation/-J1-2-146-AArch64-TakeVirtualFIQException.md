##### ​J1.2.146
AArch64_TakeVirtualFIQException

##### J1.2.146 AArch64_TakeVirtualFIQException

<div>

    // AArch64_TakeVirtualFIQException()
    // =================================
    noreturn func AArch64_TakeVirtualFIQException()
    begin
        assert PSTATE.EL IN {EL0, EL1} && EL2Enabled();
        // Virtual FIQ enabled if TGE==0 and FMO==1
        assert HCR_EL2().TGE == ‘0’ && HCR_EL2().FMO == ‘1’;
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x100;
        let except : ExceptionRecord = ExceptionSyndrome(Exception_FIQ);
        AArch64_TakeException(EL1, except, preferred_exception_return, vect_offset);
    end;

</div>
