##### ​J1.2.735 AArch64_SetDirtyState

##### J1.2.735 AArch64_SetDirtyState

<div>

    // AArch64_SetDirtyState()
    // =======================
    // Determine whether dirty state is required to be updated by HW given the fault status
    func AArch64_SetDirtyState(hd : bits(1), dbm : bits(1),
                               accdesc : AccessDescriptor,
                               fault : FaultRecord,
                               fault_perm : FaultRecord) => boolean
    begin
        if hd == ‘0’ then
            return FALSE;
        elsif !AArch64_SettingDirtyStatePermitted(fault, fault_perm) then
            return FALSE;
        elsif accdesc.acctype IN {AccessType_AT, AccessType_IC, AccessType_DC} then
            return FALSE;
        elsif !accdesc.write then
            return FALSE;
        else
            return dbm == ‘1’;
        end;
    end;

</div>
