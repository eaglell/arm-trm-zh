##### ​J1.3.46 AArch32_TakeSMCException

##### J1.3.46 AArch32_TakeSMCException

<div>

    // AArch32_TakeSMCException()
    // ==========================
    noreturn func AArch32_TakeSMCException()
    begin
        assert HaveEL(EL3) && ELUsingAArch32(EL3);
        AArch32_ITAdvance();
        HSAdvance();
        SSAdvance();
        let preferred_exception_return : bits(32) = NextInstrAddr{32}();
        let vect_offset : integer = 0x08;
        let lr_offset : integer = 0;
        AArch32_EnterMonitorMode(preferred_exception_return, lr_offset, vect_offset);
    end;

</div>
