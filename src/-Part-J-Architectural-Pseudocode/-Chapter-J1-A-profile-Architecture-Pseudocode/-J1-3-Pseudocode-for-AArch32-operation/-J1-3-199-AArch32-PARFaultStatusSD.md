##### ​J1.3.199 AArch32_PARFaultStatusSD

##### J1.3.199 AArch32_PARFaultStatusSD

<div>

    // AArch32_PARFaultStatusSD()
    // ==========================
    // Fault status field decoding of 32-bit PAR.
    func AArch32_PARFaultStatusSD(fault : FaultRecord) => bits(6)
    begin
        var syndrome : bits(6);
        syndrome[5] = if IsExternalAbort(fault) then fault.extflag else ‘0’;
        syndrome[4:0] = EncodeSDFSC(fault.statuscode, fault.level);
        return syndrome;
    end;

</div>
