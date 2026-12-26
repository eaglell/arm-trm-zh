##### ​J1.3.113
AArch32_PhysicalSErrorSyndrome

##### J1.3.113 AArch32_PhysicalSErrorSyndrome

<div>

    // AArch32_PhysicalSErrorSyndrome()
    // ================================
    // Generate SError syndrome.
    func AArch32_PhysicalSErrorSyndrome() => bits(16)
    begin
        var syndrome : bits(32) = Zeros{32};
        let fault : FaultRecord = GetPendingPhysicalSError();
        if PSTATE.EL == EL2 then
            let errstate : ErrorState = PEErrorState(fault);
            syndrome[11:10] = AArch32_EncodeAsyncErrorSyndrome(errstate);   // AET
            syndrome[9]     = fault.extflag;                                // EA
            syndrome[5:0]   = ‘010001’;                                     // DFSC
        else
            let long_format : boolean = TTBCR().EAE == ‘1’;
            syndrome = AArch32_CommonFaultStatus(fault, long_format);
        end;
        return syndrome[15:0];
    end;

</div>
