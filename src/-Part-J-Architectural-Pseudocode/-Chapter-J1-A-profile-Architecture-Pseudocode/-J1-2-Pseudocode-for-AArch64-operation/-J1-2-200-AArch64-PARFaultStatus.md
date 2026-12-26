##### ​J1.2.200 AArch64_PARFaultStatus

##### J1.2.200 AArch64_PARFaultStatus

<div>

    // AArch64_PARFaultStatus()
    // ========================
    // Fault status field decoding of 64-bit PAR.
    func AArch64_PARFaultStatus(fault : FaultRecord) => bits(6)
    begin
        var fst : bits(6);
        if fault.statuscode == Fault_Domain then
            // Report Domain fault
            assert fault.level IN {1, 2};
            fst[1:0] = if fault.level == 1 then ‘01’ else ‘10’;
            fst[5:2] = ‘1111’;
        else
            fst = EncodeLDFSC(fault.statuscode, fault.level);
        end;
        return fst;
    end;

</div>
