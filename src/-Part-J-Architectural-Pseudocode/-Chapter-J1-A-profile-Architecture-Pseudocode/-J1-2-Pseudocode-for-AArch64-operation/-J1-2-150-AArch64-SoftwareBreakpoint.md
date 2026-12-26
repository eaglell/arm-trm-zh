##### ​J1.2.150
AArch64_SoftwareBreakpoint

##### J1.2.150 AArch64_SoftwareBreakpoint

<div>

    // AArch64_SoftwareBreakpoint()
    // ============================
    noreturn func AArch64_SoftwareBreakpoint(immediate : bits(16))
    begin
        let route_to_el2 : boolean = (PSTATE.EL IN {EL0, EL1} &&
                                      EL2Enabled() && (HCR_EL2().TGE == ‘1’ || MDCR_EL2().TDE == ‘1’));
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_SoftwareBreakpoint);
        except.syndrome.iss[15:0]    = immediate;
        if UInt(PSTATE.EL) > UInt(EL1) then
            AArch64_TakeException(PSTATE.EL, except, preferred_exception_return, vect_offset);
        elsif route_to_el2 then
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        else
            AArch64_TakeException(EL1, except, preferred_exception_return, vect_offset);
        end;
    end;

</div>
