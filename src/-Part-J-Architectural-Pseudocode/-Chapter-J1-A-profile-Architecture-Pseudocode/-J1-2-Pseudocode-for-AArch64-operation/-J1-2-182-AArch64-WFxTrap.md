##### ​J1.2.182 AArch64_WFxTrap

##### J1.2.182 AArch64_WFxTrap

<div>

    // AArch64_WFxTrap()
    // =================
    // Generate an exception for a trapped WFE, WFI, WFET or WFIT instruction.
    noreturn func AArch64_WFxTrap(wfxtype : WFxType, target_el : bits(2))
    begin
        assert UInt(target_el) > UInt(PSTATE.EL);
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_WFxTrap);
        except.syndrome.iss[24:20] = ConditionSyndrome();
        case wfxtype of
            when WFxType_WFI =>
                except.syndrome.iss[1:0] = ‘00’;
            when WFxType_WFE =>
                except.syndrome.iss[1:0] = ‘01’;
            when WFxType_WFIT =>
                except.syndrome.iss[1:0] = ‘10’;
                except.syndrome.iss[2]   = ‘1’;   // Register field is valid
                except.syndrome.iss[9:5] = ThisInstr()[4:0];
            when WFxType_WFET =>
                except.syndrome.iss[1:0] = ‘11’;
                except.syndrome.iss[2]   = ‘1’;   // Register field is valid
                except.syndrome.iss[9:5] = ThisInstr()[4:0];
        end;
        if target_el == EL1 && EL2Enabled() && HCR_EL2().TGE == ‘1’ then
            AArch64_TakeException(EL2, except, preferred_exception_return, vect_offset);
        else
            AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
        end;
    end;

</div>
