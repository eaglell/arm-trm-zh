##### ​J1.3.29
AArch32_TakePhysicalSErrorException

##### J1.3.29 AArch32_TakePhysicalSErrorException

<div>

    // AArch32_TakePhysicalSErrorException()
    // =====================================
    noreturn func AArch32_TakePhysicalSErrorException(implicit_esb : boolean)
    begin
        var masked : boolean;
        var target_el : bits(2);
        (masked, target_el) = PhysicalSErrorTarget();
        assert !masked;
        // Check if routed to AArch64 state
        if !ELUsingAArch32(target_el) then
            AArch64_TakePhysicalSErrorException(implicit_esb);
        end;
        let preferred_exception_return : bits(32) = ThisInstrAddr{32}();
        let vect_offset : integer = 0x10;
        let fault : FaultRecord   = GetPendingPhysicalSError();
        let lr_offset : integer   = 8;
        let except : ExceptionRecord   = AArch32_AbortSyndrome(Exception_DataAbort, fault, target_el);
        let route_to_monitor : boolean = (target_el == EL3);
        if IsSErrorEdgeTriggered() then
            ClearPendingPhysicalSError();
        end;
        case target_el of
            when EL3 =>
                AArch32_ReportDataAbort(route_to_monitor, fault);
                AArch32_EnterMonitorMode(preferred_exception_return, lr_offset, vect_offset);
            when EL2 =>
                if PSTATE.EL == EL2 then
                    AArch32_EnterHypMode(except, preferred_exception_return, vect_offset);
                else
                    AArch32_EnterHypMode(except, preferred_exception_return, 0x14);
                end;
            when EL1 =>
                AArch32_ReportDataAbort(route_to_monitor, fault);
                AArch32_EnterMode(M32_Abort, preferred_exception_return, lr_offset, vect_offset);
            otherwise =>
                unreachable;
        end;
    end;

</div>
