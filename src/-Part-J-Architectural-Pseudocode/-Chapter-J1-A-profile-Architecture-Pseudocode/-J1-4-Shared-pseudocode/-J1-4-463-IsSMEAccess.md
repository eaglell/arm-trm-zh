##### ​J1.4.463 IsSMEAccess

##### J1.4.463 IsSMEAccess

<div>

    // IsSMEAccess()
    // =============
    // Return TRUE if access is of SME load/stores.
    func IsSMEAccess(accdesc : AccessDescriptor) => boolean
    begin
        return accdesc.acctype == AccessType_SME;
    end;

</div>
