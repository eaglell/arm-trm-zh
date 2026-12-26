##### ​J1.2.153
AArch64_WatchpointException

##### J1.2.153 AArch64_WatchpointException

<div>

    // AArch64_WatchpointException()
    // =============================
    noreturn func AArch64_WatchpointException(fault : FaultRecord)
    begin
        assert PSTATE.EL != EL3;
        let route_to_el2 : boolean = (PSTATE.EL IN {EL0, EL1} && EL2Enabled() &&
                                      (HCR_EL2().TGE == ‘1’ || MDCR_EL2().TDE == ‘1’));
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        var target_el : bits(2);
        let vect_offset : integer = 0x0;
        target_el = if (PSTATE.EL == EL2 || route_to_el2) then EL2 else EL1;
        var except : ExceptionRecord;
        if IsFeatureImplemented(FEAT_NV2) && fault.accessdesc.acctype == AccessType_NV2 then
            except = AArch64_AbortSyndrome(Exception_NV2Watchpoint, fault, target_el);
        else
            except = AArch64_AbortSyndrome(Exception_Watchpoint, fault, target_el);
        end;
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>
