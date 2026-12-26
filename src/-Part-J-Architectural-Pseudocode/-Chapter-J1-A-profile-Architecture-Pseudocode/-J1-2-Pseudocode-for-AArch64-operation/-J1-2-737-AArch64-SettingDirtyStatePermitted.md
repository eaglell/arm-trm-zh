##### ​J1.2.737
AArch64_SettingDirtyStatePermitted

##### J1.2.737 AArch64_SettingDirtyStatePermitted

<div>

    // AArch64_SettingDirtyStatePermitted()
    // ====================================
    // Determine whether the dirty state could be set by HW given the fault status
    func AArch64_SettingDirtyStatePermitted(fault : FaultRecord, fault_perm : FaultRecord) => boolean
    begin
        if fault_perm.statuscode != Fault_None then
            return FALSE;
        elsif fault.statuscode == Fault_None then
            return TRUE;
        elsif fault.statuscode == Fault_Alignment then
            return ConstrainUnpredictableBool(Unpredictable_DBUPDATE);
        else
            return FALSE;
        end;
    end;

</div>
