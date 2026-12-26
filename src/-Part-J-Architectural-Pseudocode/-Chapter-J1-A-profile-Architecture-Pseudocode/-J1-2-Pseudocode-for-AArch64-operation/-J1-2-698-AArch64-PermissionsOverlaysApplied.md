##### ​J1.2.698
AArch64_PermissionsOverlaysApplied

##### J1.2.698 AArch64_PermissionsOverlaysApplied

<div>

    // AArch64_PermissionsOverlaysApplied()
    // ====================================
    // Returns TRUE if Permission overlays are applied for the given access type.
    func AArch64_PermissionsOverlaysApplied(acctype : AccessType) => boolean
    begin
        case acctype of
            when AccessType_SPE        => return FALSE;
            when AccessType_TRBE       => return FALSE;
            otherwise                  => return TRUE;
        end;
    end;

</div>
