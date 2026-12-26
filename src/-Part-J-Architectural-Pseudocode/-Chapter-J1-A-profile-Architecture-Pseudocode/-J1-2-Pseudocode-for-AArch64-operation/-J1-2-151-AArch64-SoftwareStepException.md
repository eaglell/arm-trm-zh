##### ​J1.2.151
AArch64_SoftwareStepException

##### J1.2.151 AArch64_SoftwareStepException

<div>

    // AArch64_SoftwareStepException()
    // ===============================
    noreturn func AArch64_SoftwareStepException()
    begin
        assert PSTATE.EL != EL3;
        let route_to_el2 : boolean = (PSTATE.EL IN {EL0, EL1} && EL2Enabled() &&
                                      (HCR_EL2().TGE == ‘1’ || MDCR_EL2().TDE == ‘1’));
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_SoftwareStep);
        except.syndrome.iss[5:0] = ‘100010’;                // IFSC = Debug Exception
        if PSTATE.EL == EL2 || route_to_el2 then
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        else
            AArch64_TakeException(EL1, except, preferred_exception_return, vect_offset);
        end;
    end;

</div>
