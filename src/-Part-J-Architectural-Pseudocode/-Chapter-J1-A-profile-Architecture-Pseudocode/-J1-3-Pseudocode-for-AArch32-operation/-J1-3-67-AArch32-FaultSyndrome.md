##### ​J1.3.67 AArch32_FaultSyndrome

##### J1.3.67 AArch32_FaultSyndrome

<div>

    // AArch32_FaultSyndrome()
    // =======================
    // Creates an exception syndrome value for Abort and Watchpoint
    // exceptions taken to AArch32 Hyp mode.
    func AArch32_FaultSyndrome(exceptype : Exception, fault : FaultRecord) => bits(25)
    begin
        assert fault.statuscode != Fault_None;
        var isstype : IssType;
        isstype.iss  = Zeros{25};
        let d_side : boolean = exceptype == Exception_DataAbort;
        if IsFeatureImplemented(FEAT_RAS) && IsAsyncAbort(fault) then
            let errstate : ErrorState = PEErrorState(fault);
            isstype.iss[11:10] = AArch32_EncodeAsyncErrorSyndrome(errstate); // AET
        end;
        if d_side then
            if AArch32_InstructionSyndromeValid(fault) then
                isstype.iss[24:14] = LSInstructionSyndrome();
            end;
            if fault.accessdesc.acctype IN {AccessType_DC, AccessType_IC, AccessType_AT} then
                isstype.iss[8] = ‘1’;
            end;
            if fault.accessdesc.acctype IN {AccessType_DC, AccessType_IC, AccessType_AT} then
                isstype.iss[6] = ‘1’;
            elsif fault.statuscode == Fault_Exclusive then
                isstype.iss[6] = ARBITRARY : bit;
            else
                isstype.iss[6] = if fault.write then ‘1’ else ‘0’;
            end;
        end;
        if IsExternalAbort(fault) then isstype.iss[9] = fault.extflag; end;
        isstype.iss[7] = if fault.s2fs1walk then ‘1’ else ‘0’;
        isstype.iss[5:0] = EncodeLDFSC(fault.statuscode, fault.level);
        return isstype.iss;
    end;

</div>
