##### ​J1.3.30
AArch32_TakeVirtualFIQException

##### J1.3.30 AArch32_TakeVirtualFIQException

<div>

    // AArch32_TakeVirtualFIQException()
    // =================================
    noreturn func AArch32_TakeVirtualFIQException()
    begin
        assert PSTATE.EL IN {EL0, EL1} && EL2Enabled();
        if ELUsingAArch32(EL2) then  // Virtual FIQ enabled if TGE==0 and FMO==1
            assert HCR().TGE == ‘0’ && HCR().FMO == ‘1’;
        else
            assert HCR_EL2().TGE == ‘0’ && HCR_EL2().FMO == ‘1’;
        end;
        // Check if routed to AArch64 state
        if PSTATE.EL == EL0 && !ELUsingAArch32(EL1) then AArch64_TakeVirtualFIQException(); end;
        let preferred_exception_return : bits(32)= ThisInstrAddr{32}();
        let vect_offset : integer = 0x1C;
        let lr_offset : integer   = 4;
        AArch32_EnterMode(M32_FIQ, preferred_exception_return, lr_offset, vect_offset);
    end;

</div>
