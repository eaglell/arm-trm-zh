##### ​J1.2.728 AArch64_MemSwapTableDesc

##### J1.2.728 AArch64_MemSwapTableDesc

<div>

    // AArch64_MemSwapTableDesc()
    // ==========================
    // Perform HW update of table descriptor as an atomic operation
    func AArch64_MemSwapTableDesc{N : integer{64, 128}}(fault_in : FaultRecord, prev_desc : bits(N),
                                                        new_desc : bits(N), ee : bit,
                                                        descaccess : AccessDescriptor,
                                                        descpaddr : AddressDescriptor
                                                    ) => (FaultRecord, bits(N))
    begin
        assert descaccess.acctype == AccessType_TTW;
        var fault : FaultRecord = fault_in;
        var iswrite : boolean;
        if IsFeatureImplemented(FEAT_RME) then
            fault.gpcf = GranuleProtectionCheck(descpaddr, descaccess);
            if fault.gpcf.gpf != GPCF_None then
                fault.statuscode = Fault_GPCFOnWalk;
                fault.paddress   = descpaddr.paddress;
                fault.gpcfs2walk = fault.secondstage;
                return (fault, ARBITRARY : bits(N));
            end;
        end;
        // All observers in the shareability domain observe the
        // following memory read and write accesses atomically.
        var mem_desc : bits(N);
        var memstatus : PhysMemRetStatus;
        (memstatus, mem_desc) = PhysMemRead{N}(descpaddr, descaccess);
        if ee == ‘1’ then
            mem_desc = BigEndianReverse{N}(mem_desc);
        end;
        if IsFault(memstatus) then
            iswrite = FALSE;
            fault = HandleExternalTTWAbort(memstatus, iswrite, descpaddr, descaccess, N DIV 8, fault);
            if IsFault(fault.statuscode) then
                return (fault, ARBITRARY : bits(N));
            end;
        end;
        if mem_desc == prev_desc  then
            let ordered_new_desc : bits(N) = (if ee == ‘1’ then BigEndianReverse{N}(new_desc)
                                                           else new_desc);
            memstatus = PhysMemWrite{N}(descpaddr, descaccess, ordered_new_desc);
            if IsFault(memstatus) then
                iswrite = TRUE;
                fault = HandleExternalTTWAbort(memstatus, iswrite, descpaddr, descaccess, N DIV 8,
                                               fault);
                if IsFault(fault.statuscode) then
                    return (fault, ARBITRARY : bits(N));
                end;
            end;
            // Reflect what is now in memory (in little endian format)
            mem_desc = new_desc;
        end;
        return (fault, mem_desc);
    end;

</div>
