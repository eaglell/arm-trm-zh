##### ​J1.4.43 IsMostSecureAccess

##### J1.4.43 IsMostSecureAccess

<div>

    // IsMostSecureAccess()
    // ====================
    // Returns TRUE if the security state of an access is the most secure PAS.
    func IsMostSecureAccess(addrdesc : AddressDescriptor) => boolean
    begin
        if IsFeatureImplemented(FEAT_RME) then
            return addrdesc.paddress.paspace == PAS_Root;
        elsif HaveEL(EL3) || SecureOnlyImplementation() then
            return addrdesc.paddress.paspace == PAS_Secure;
        else
            assert addrdesc.paddress.paspace == PAS_NonSecure;
            return TRUE;
        end;
    end;

</div>
