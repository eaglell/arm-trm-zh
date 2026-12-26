##### ​J1.2.152
AArch64_VectorCatchException

##### J1.2.152 AArch64_VectorCatchException

<div>

    // AArch64_VectorCatchException()
    // ==============================
    // Vector Catch taken from EL0 or EL1 to EL2. This can only be called when debug exceptions are
    // being routed to EL2, as Vector Catch is a legacy debug event.
    noreturn func AArch64_VectorCatchException(fault : FaultRecord)
    begin
        assert PSTATE.EL != EL2;
        assert EL2Enabled() && (HCR_EL2().TGE == ‘1’ || MDCR_EL2().TDE == ‘1’);
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        let vaddress : bits(64)      = ARBITRARY : bits(64);
        let except : ExceptionRecord = AArch64_AbortSyndrome(Exception_VectorCatch, fault, EL2);
        AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
    end;

</div>
