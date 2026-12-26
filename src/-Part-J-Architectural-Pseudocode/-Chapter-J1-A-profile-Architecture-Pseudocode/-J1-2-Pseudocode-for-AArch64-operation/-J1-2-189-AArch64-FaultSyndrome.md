##### ​J1.2.189 AArch64_FaultSyndrome

##### J1.2.189 AArch64_FaultSyndrome

<div>

    // AArch64_FaultSyndrome()
    // =======================
    // Creates an exception syndrome value for Abort and Watchpoint
    // exceptions taken to an Exception level using AArch64.
    func AArch64_FaultSyndrome(exceptype : Exception, fault : FaultRecord,
                               target_el : bits(2)) => IssType
    begin
        assert fault.statuscode != Fault_None;
        var isstype : IssType;
        isstype.iss  = Zeros{25};
        isstype.iss2 = Zeros{24};
        let d_side : boolean = exceptype IN {Exception_DataAbort, Exception_NV2DataAbort,
                                             Exception_Watchpoint, Exception_NV2Watchpoint};
        if IsFeatureImplemented(FEAT_RAS) && fault.statuscode == Fault_SyncExternal then
            let errstate : ErrorState = PEErrorState(fault);
            isstype.iss[12:11] = AArch64_EncodeSyncErrorSyndrome(errstate);  // SET
        end;
        if d_side then
            if AArch64_InstructionSyndromeValid(fault) then
                if fault.accessdesc.ls64 then
                    (isstype.iss2, isstype.iss[24:14]) = LS64InstructionSyndrome();
                    if fault.statuscode IN {Fault_AccessFlag, Fault_Translation, Fault_Permission} then
                        isstype.iss[12:11] = GetLoadStoreType();
                    end;
                else
                    isstype.iss[24:14] = LSInstructionSyndrome();
                end;
            end;
            if (IsFeatureImplemented(FEAT_EAESR) && exceptype == Exception_DataAbort &&
                  !fault.s2fs1walk && ! fault.accessdesc.acctype IN {AccessType_DC,
                                                                     AccessType_IC,
                                                                     AccessType_AT,
                                                                     AccessType_NV2}) then
                // LST2 field
                if fault.accessdesc.atomicop then
                    isstype.iss2[15:13] = ‘001’;    // Data Abort is from an Atomic instruction
                elsif (fault.accessdesc.acctype == AccessType_DCZero &&
                         fault.accessdesc.cachetype IN {CacheType_Data, CacheType_Data_Tag}) then
                    isstype.iss2[15:13] = ‘010’;    // Data Abort is from a DC ZVA or DC GZVA
                end;
                // Unpriv field
                if (fault.accessdesc.el == EL0 && PSTATE.EL != EL0 &&
                      fault.accessdesc.acctype IN {AccessType_GPR,
                                                   AccessType_GCS,
                                                   AccessType_ASIMD}) then
                    isstype.iss2[12] = ‘1’;         // Data Abort is from an unprivileged load or store
                end;
            end;
            if fault.accessdesc.acctype == AccessType_GCS then
                isstype.iss2[8] = ‘1’;
            end;
            if exceptype IN {Exception_Watchpoint, Exception_NV2Watchpoint} then
                isstype.iss[23:0] = WatchpointRelatedSyndrome(fault);
            end;
            if IsFeatureImplemented(FEAT_NV2) && fault.accessdesc.acctype == AccessType_NV2 then
                isstype.iss[13] = ‘1’;   // Fault is generated by use of VNCR_EL2
            end;
            if fault.accessdesc.acctype IN {AccessType_DC, AccessType_IC, AccessType_AT} then
                isstype.iss[8] = ‘1’;
            end;
            if fault.accessdesc.acctype IN {AccessType_DC, AccessType_IC, AccessType_AT} then
                isstype.iss[6] = ‘1’;
            elsif fault.statuscode IN {Fault_UnsupportedAtomicHWUpdate, Fault_Exclusive} then
                isstype.iss[6] = ARBITRARY : bit;
            elsif fault.accessdesc.atomicop && IsExternalAbort(fault) then
                isstype.iss[6] = ARBITRARY : bit;
            else
                isstype.iss[6] = if fault.write then ‘1’ else ‘0’;
            end;
            isstype.iss2[9] = if fault.tagaccess then ‘1’ else ‘0’;
            if exceptype IN {Exception_DataAbort, Exception_NV2DataAbort} then
                isstype.iss2[5] = if fault.dirtybit then ‘1’ else ‘0’;
                isstype.iss2[6] = if fault.overlay then ‘1’ else ‘0’;
                if isstype.iss[24] == ‘0’ then
                    isstype.iss[21] = if fault.toplevel then ‘1’ else ‘0’;
                end;
                isstype.iss2[7] = if fault.assuredonly then ‘1’ else ‘0’;
                isstype.iss2[10] = if fault.s1tagnotdata then ‘1’ else ‘0’;
            end;
        else
            if exceptype == Exception_InstructionAbort then
                isstype.iss2[5] = if fault.dirtybit then ‘1’ else ‘0’;
                isstype.iss[21] = if fault.toplevel then ‘1’ else ‘0’;
                isstype.iss2[7] = if fault.assuredonly then ‘1’ else ‘0’;
                isstype.iss2[6] = if fault.overlay then ‘1’ else ‘0’;
            end;
        end;
        if fault.hdbssf then
            isstype.iss2[11] = ‘1’;
        end;
        if (IsFeatureImplemented(FEAT_PFAR) && IsExternalSyncAbort(fault) &&
              !(EL2Enabled() && HCR_EL2().VM::EffectiveHCR_EL2_DC() != ‘00’ && target_el == EL1)) then
            isstype.iss[14] = if IsPFARValid(fault) then ‘1’ else ‘0’;
        end;
        if IsExternalAbort(fault) then isstype.iss[9] = fault.extflag; end;
        isstype.iss[7] = if fault.s2fs1walk then ‘1’ else ‘0’;
        isstype.iss[5:0] = EncodeLDFSC(fault.statuscode, fault.level);
        return isstype;
    end;

</div>
