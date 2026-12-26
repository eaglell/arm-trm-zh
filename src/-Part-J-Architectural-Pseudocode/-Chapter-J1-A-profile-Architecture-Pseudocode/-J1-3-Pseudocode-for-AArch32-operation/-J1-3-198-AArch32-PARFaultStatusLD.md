##### ​J1.3.198 AArch32_PARFaultStatusLD

##### J1.3.198 AArch32_PARFaultStatusLD

<div>

    // AArch32_PARFaultStatusLD()
    // ==========================
    // Fault status field decoding of 64-bit PAR
    func AArch32_PARFaultStatusLD(fault : FaultRecord) => bits(6)
    begin
        var syndrome : bits(6);
        if fault.statuscode == Fault_Domain then
            // Report Domain fault
            assert fault.level IN {1, 2};
            syndrome[1:0] = if fault.level == 1 then ‘01’ else ‘10’;
            syndrome[5:2] = ‘1111’;
        else
            syndrome = EncodeLDFSC(fault.statuscode, fault.level);
        end;
        return syndrome;
    end;

</div>
