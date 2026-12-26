##### ​J1.2.734 AArch64_SetAccessFlag

##### J1.2.734 AArch64_SetAccessFlag

<div>

    // AArch64_SetAccessFlag()
    // =======================
    // Determine whether the access flag could be set by HW given the fault status
    func AArch64_SetAccessFlag(ha : bit, accdesc : AccessDescriptor, fault : FaultRecord,
                               fault_perm : FaultRecord) => boolean
    begin
        if ha == ‘0’ || !AArch64_SettingAccessFlagPermitted(fault, fault_perm) then
            return FALSE;
        elsif accdesc.acctype == AccessType_AT then
            return ImpDefBool(“AT updates AF”);
        elsif accdesc.acctype IN {AccessType_DC, AccessType_IC} then
            return ImpDefBool(“Generate access flag fault on IC/DC operations”);
        else
            // Set descriptor AF bit
            return TRUE;
        end;
    end;

</div>
