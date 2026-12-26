##### ​J1.3.101
AArch32_UnalignedAccessFaults

##### J1.3.101 AArch32_UnalignedAccessFaults

<div>

    // AArch32_UnalignedAccessFaults()
    // ===============================
    // Determine whether the unaligned access generates an Alignment fault
    func AArch32_UnalignedAccessFaults(accdesc : AccessDescriptor) => boolean
    begin
        return (AlignmentEnforced() ||
                accdesc.a32lsmd     ||
                accdesc.exclusive   ||
                accdesc.acqsc       ||
                accdesc.relsc);
    end;

</div>
