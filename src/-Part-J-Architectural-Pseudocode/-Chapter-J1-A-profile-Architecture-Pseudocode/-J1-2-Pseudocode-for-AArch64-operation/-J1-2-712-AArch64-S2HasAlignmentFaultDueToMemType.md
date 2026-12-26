##### ​J1.2.712
AArch64_S2HasAlignmentFaultDueToMemType

##### J1.2.712 AArch64_S2HasAlignmentFaultDueToMemType

<div>

    // AArch64_S2HasAlignmentFaultDueToMemType()
    // =========================================
    // Returns whether stage 2 output fails alignment requirement on data accesses due to memory type
    func AArch64_S2HasAlignmentFaultDueToMemType(accdesc : AccessDescriptor, aligned : boolean,
                                                 memattrs : MemoryAttributes) => boolean
    begin
        if accdesc.exclusive || accdesc.atomicop || accdesc.acqsc || accdesc.acqpc || accdesc.relsc then
            if (!aligned && !(IsWBShareable(memattrs) && S2DCacheEnabled()) &&
                    ConstrainUnpredictableBool(Unpredictable_LSE2_ALIGNMENT_FAULT)) then
                return TRUE;
            end;
        end;
        if memattrs.memtype != MemType_Device then
            return FALSE;
        elsif ((accdesc.acctype == AccessType_DCZero &&
                  accdesc.cachetype IN {CacheType_Tag, CacheType_TagWrite, CacheType_TagZero}) ||
                 accdesc.stzgm) then
            return ConstrainUnpredictable(Unpredictable_DEVICETAGSTORE) == Constraint_FAULT;
        elsif accdesc.acctype == AccessType_DCZero then
            return TRUE;
        elsif !aligned then
            return !(ImpDefBool(“Device location supports unaligned access”));
        else
            return FALSE;
        end;
    end;

</div>
