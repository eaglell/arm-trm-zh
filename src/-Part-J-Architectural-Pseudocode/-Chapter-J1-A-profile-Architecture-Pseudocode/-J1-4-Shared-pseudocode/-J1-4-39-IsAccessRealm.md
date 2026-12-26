##### ​J1.4.39 IsAccessRealm

##### J1.4.39 IsAccessRealm

<div>

    // IsAccessRealm()
    // ===============
    // Returns TRUE when an access is Realm
    func IsAccessRealm(addrdesc : AddressDescriptor) => boolean
    begin
        return addrdesc.paddress.paspace == PAS_Realm;
    end;

</div>
