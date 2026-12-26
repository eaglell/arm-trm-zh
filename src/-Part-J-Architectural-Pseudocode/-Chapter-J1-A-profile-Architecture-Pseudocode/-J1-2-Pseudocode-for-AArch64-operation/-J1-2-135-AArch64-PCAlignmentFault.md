##### ​J1.2.135 AArch64_PCAlignmentFault

##### J1.2.135 AArch64_PCAlignmentFault

<div>

    // AArch64_PCAlignmentFault()
    // ==========================
    // Called on unaligned program counter in AArch64 state.
    noreturn func AArch64_PCAlignmentFault()
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_PCAlignment);
        except.vaddress = ThisInstrAddr{64}();
        var target_el : bits(2) = EL1;
        if UInt(PSTATE.EL) > UInt(EL1) then
            target_el = PSTATE.EL;
        elsif EL2Enabled() && HCR_EL2().TGE == ‘1’ then
            target_el = EL2;
        end;
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>
