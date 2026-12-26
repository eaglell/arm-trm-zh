##### ​J1.3.212 AArch32_CheckVectorCatch

##### J1.3.212 AArch32_CheckVectorCatch

<div>

    // AArch32_CheckVectorCatch()
    // ==========================
    // Called before executing the instruction of length “size” bytes at “vaddress” in an AArch32
    // translation regime, when debug exceptions are enabled.
    func AArch32_CheckVectorCatch(fault_in : FaultRecord, vaddress : bits(32),
                                  size : integer) => FaultRecord
    begin
        assert ELUsingAArch32(S1TranslationRegime());
        var fault : FaultRecord = fault_in;
        var match : boolean = AArch32_VCRMatch(vaddress);
        if size == 4 && !match && AArch32_VCRMatch(vaddress + 2) then
            match = ConstrainUnpredictableBool(Unpredictable_VCMATCHHALF);
        end;
        if match then
            fault.statuscode = Fault_Debug;
            fault.debugmoe   = DebugException_VectorCatch;
        end;
        return fault;
    end;

</div>
