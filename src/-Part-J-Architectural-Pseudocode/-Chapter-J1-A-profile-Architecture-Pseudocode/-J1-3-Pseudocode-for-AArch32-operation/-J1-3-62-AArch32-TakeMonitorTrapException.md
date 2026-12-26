##### ​J1.3.62
AArch32_TakeMonitorTrapException

##### J1.3.62 AArch32_TakeMonitorTrapException

<div>

    // AArch32_TakeMonitorTrapException()
    // ==================================
    // Exceptions routed to Monitor mode as a Monitor Trap exception.
    noreturn func AArch32_TakeMonitorTrapException()
    begin
        assert HaveEL(EL3) && ELUsingAArch32(EL3);
        let preferred_exception_return :  bits(32) = ThisInstrAddr{32}();
        let vect_offset : integer = 0x04;
        let lr_offset : integer = if CurrentInstrSet() == InstrSet_A32 then 4 else 2;
        AArch32_EnterMonitorMode(preferred_exception_return, lr_offset, vect_offset);
    end;

</div>
