##### ​J1.4.26 AllowRASMemoryMappedAccess

##### J1.4.26 AllowRASMemoryMappedAccess

<div>

    // AllowRASMemoryMappedAccess()
    // ============================
    // Returns TRUE if read and/or write access to RAS memory-mapped registers is
    // permitted for the given access.
    func AllowRASMemoryMappedAccess(addrdesc : AddressDescriptor, iswrite : boolean) => boolean
    begin
        // An access from the most secure implemented PAS is always permitted.
        if IsMostSecureAccess(addrdesc) then
            return TRUE;
        end;
        if IsFeatureImplemented(FEAT_RASSA_ACR) && IsFeatureImplemented(FEAT_RASSAv2) then
            var ra : bits(2);
            let implements_rl_and_s : boolean = (IsFeatureImplemented(FEAT_RME) &&
                                                 ImpDefBool(
                  “the error record group allows configuration of Secure and Realm register accesses”));
            if IsAccessRealm(addrdesc) then
                ra = if implements_rl_and_s then ERRACR().RLRA else ERRACR().NSRA;
            elsif IsAccessSecure(addrdesc) then
                ra = if implements_rl_and_s then ERRACR().SRA else ERRACR().NSRA;
            elsif IsAccessNonSecure(addrdesc) then
                ra = ERRACR().NSRA;
            else
                unreachable;
            end;
            // ‘10’ is reserved
            if ra == ‘10’ then (-, ra) = ConstrainUnpredictableBits{2}(Unpredictable_RES_RA); end;
            // Interpret configured permissions to a boolean for the requested access
            case ra of
                when ‘00’ => return FALSE;          // RAZ/WI => no read or write
                when ‘01’ => return !iswrite;       // RO => reads allowed, writes not
                when ‘11’ => return TRUE;           // RW => both allowed
                otherwise => unreachable;
            end;
        end;
        return ImpDefBool(“error records are accessible to all PAS”);
    end;

</div>
