##### ​J1.2.166
AArch64_AdvSIMDFPAccessTrap

##### J1.2.166 AArch64_AdvSIMDFPAccessTrap

<div>

    // AArch64_AdvSIMDFPAccessTrap()
    // =============================
    // Trapped access to Advanced SIMD or FP registers due to CPACR.
    noreturn func AArch64_AdvSIMDFPAccessTrap(target_el : bits(2))
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        var except : ExceptionRecord;
        let vect_offset : integer = 0x0;
        let route_to_el2 : boolean = (target_el == EL1 && EL2Enabled() && HCR_EL2().TGE == ‘1’);
        if route_to_el2 then
            except = ExceptionSyndrome(Exception_Uncategorized);
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        else
            except = ExceptionSyndrome(Exception_AdvSIMDFPAccessTrap);
            except.syndrome.iss[24:20] = ConditionSyndrome();
            AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
        end;
        return;
    end;

</div>
