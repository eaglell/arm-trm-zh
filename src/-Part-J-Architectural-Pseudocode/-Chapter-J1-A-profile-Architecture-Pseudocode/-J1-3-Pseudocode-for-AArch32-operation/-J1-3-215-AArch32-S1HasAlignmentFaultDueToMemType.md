##### ​J1.3.215
AArch32_S1HasAlignmentFaultDueToMemType

##### J1.3.215 AArch32_S1HasAlignmentFaultDueToMemType

<div>

    // AArch32_S1HasAlignmentFaultDueToMemType()
    // =========================================
    // Returns whether stage 1 output fails alignment requirement on data accesses to memory type
    func AArch32_S1HasAlignmentFaultDueToMemType(accdesc : AccessDescriptor, aligned : boolean,
                                                 ntlsmd : bit, memattrs : MemoryAttributes) => boolean
    begin
        if memattrs.memtype != MemType_Device then
            return FALSE;
        elsif accdesc.a32lsmd && ntlsmd == ‘0’ then
            return memattrs.device != DeviceType_GRE;
        elsif accdesc.acctype == AccessType_DCZero then
            return TRUE;
        elsif !aligned then
            return !(ImpDefBool(“Device location supports unaligned access”));
        else
            return FALSE;
        end;
    end;

</div>
