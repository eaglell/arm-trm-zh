##### ​J1.3.66 AArch32_DomainValid

##### J1.3.66 AArch32_DomainValid

<div>

    // AArch32_DomainValid()
    // =====================
    // Returns TRUE if the Domain is valid for a Short-descriptor translation scheme.
    func AArch32_DomainValid(statuscode : Fault, level : integer) => boolean
    begin
        assert statuscode != Fault_None;
        case statuscode of
            when Fault_Domain =>
                return TRUE;
            when {Fault_Translation,
                  Fault_AccessFlag,
                  Fault_SyncExternalOnWalk,
                  Fault_SyncParityOnWalk} =>
                return level == 2;
            otherwise =>
                return FALSE;
        end;
    end;

</div>
