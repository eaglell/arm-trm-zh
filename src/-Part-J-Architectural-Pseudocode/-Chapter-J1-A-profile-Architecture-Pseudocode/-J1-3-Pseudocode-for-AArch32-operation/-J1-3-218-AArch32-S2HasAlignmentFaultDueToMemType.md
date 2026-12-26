##### ​J1.3.218
AArch32_S2HasAlignmentFaultDueToMemType

##### J1.3.218 AArch32_S2HasAlignmentFaultDueToMemType

<div>

    // AArch32_S2HasAlignmentFaultDueToMemType()
    // =========================================
    // Returns whether stage 2 output fails alignment requirement on data accesses due to memory type
    func AArch32_S2HasAlignmentFaultDueToMemType(accdesc : AccessDescriptor, aligned : boolean,
                                                 memattrs : MemoryAttributes) => boolean
    begin
        if memattrs.memtype != MemType_Device then
            return FALSE;
        elsif accdesc.acctype == AccessType_DCZero then
            return TRUE;
        elsif !aligned then
            return !(ImpDefBool(“Device location supports unaligned access”));
        else
            return FALSE;
        end;
    end;

</div>
