##### ​J1.3.111 AArch32_ESBOperation

##### J1.3.111 AArch32_ESBOperation

<div>

    // AArch32_ESBOperation()
    // ======================
    // Perform the AArch32 ESB operation for ESB executed in AArch32 state.
    func AArch32_ESBOperation()
    begin
        var masked : boolean;
        var target_el : bits(2);
        (masked, target_el) = PhysicalSErrorTarget();
        // Check if routed to AArch64 state
        if !masked && !ELUsingAArch32(target_el) then
            AArch64_ESBOperation();
            return;
        end;
        // Check for a masked Physical SError pending that can be synchronized
        // by an Error synchronization event.
        if masked && IsSynchronizablePhysicalSErrorPending() then
            var syndrome : bits(32) = Zeros{32};
            syndrome[31] = ‘1’;  // A
            syndrome[15:0] = AArch32_PhysicalSErrorSyndrome();
            DISR() = syndrome;
            ClearPendingPhysicalSError();
        end;
        return;
    end;

</div>
