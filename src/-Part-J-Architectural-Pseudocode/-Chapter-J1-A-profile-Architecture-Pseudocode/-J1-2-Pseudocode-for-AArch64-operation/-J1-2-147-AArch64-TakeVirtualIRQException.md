##### ​J1.2.147
AArch64_TakeVirtualIRQException

##### J1.2.147 AArch64_TakeVirtualIRQException

<div>

    // AArch64_TakeVirtualIRQException()
    // =================================
    noreturn func AArch64_TakeVirtualIRQException()
    begin
        assert PSTATE.EL IN {EL0, EL1} && EL2Enabled();
        // Virtual IRQ enabled if TGE==0 and IMO==1
        assert HCR_EL2().TGE == ‘0’ && HCR_EL2().IMO == ‘1’;
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x80;
        let except : ExceptionRecord = ExceptionSyndrome(Exception_IRQ);
        AArch64_TakeException(EL1, except, preferred_exception_return, vect_offset);
    end;

</div>
