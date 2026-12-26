##### ​J1.3.22 AArch32_CommonFaultStatus

##### J1.3.22 AArch32_CommonFaultStatus

<div>

    // AArch32_CommonFaultStatus()
    // ===========================
    // Return the common part of the fault status on reporting a Data
    // or Prefetch Abort.
    func AArch32_CommonFaultStatus(fault : FaultRecord, long_format : boolean) => bits(32)
    begin
        var target : bits(32) = Zeros{32};
        if IsFeatureImplemented(FEAT_RAS) && IsAsyncAbort(fault) then
            let errstate : ErrorState = PEErrorState(fault);
            target[15:14] = AArch32_EncodeAsyncErrorSyndrome(errstate);   // AET
        end;
        if IsExternalAbort(fault) then target[12] = fault.extflag; end;   // ExT
        target[9] = if long_format then ‘1’ else ‘0’;                     // LPAE
        if long_format then                                               // Long-descriptor format
            target[5:0]    = EncodeLDFSC(fault.statuscode, fault.level);  // STATUS
        else                                                              // Short-descriptor format
            target[10, 3:0] = EncodeSDFSC(fault.statuscode, fault.level); // FS
        end;
        return target;
    end;

</div>
