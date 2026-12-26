##### ​J1.2.423 AArch64_ESBOperation

##### J1.2.423 AArch64_ESBOperation

<div>

    // AArch64_ESBOperation()
    // ======================
    // Perform the AArch64 ESB operation, either for ESB executed in AArch64 state, or for
    // ESB in AArch32 state when SError exceptions are routed to an Exception level using AArch64.
    func AArch64_ESBOperation()
    begin
        var target_el : bits(2);
        var masked : boolean;
        (masked, target_el) = PhysicalSErrorTarget();
        // Check for a masked Physical SError pending that can be synchronized
        // by an Error synchronization event.
        if masked && IsSynchronizablePhysicalSErrorPending() then
            // This function might be called for an interprocessing case, and INTdis is masking
            // the SError exception.
            if ELUsingAArch32(S1TranslationRegime()) then
                var syndrome : bits(32) = Zeros{32};
                syndrome[31]      = ‘1’;    // A
                syndrome[15:0]    = AArch32_PhysicalSErrorSyndrome();
                DISR()            = syndrome;
            else
                let implicit_esb : boolean = FALSE;
                let is_esb : boolean       = TRUE;
                var syndrome : bits(64)    = Zeros{64};
                syndrome[31]   = ‘1’;       // A
                syndrome[24:0] = AArch64_PhysicalSErrorSyndrome(is_esb, implicit_esb);
                DISR_EL1()     = syndrome;
            end;
            ClearPendingPhysicalSError();   // Set ISR_EL1.A to 0
        end;
        return;
    end;

</div>
