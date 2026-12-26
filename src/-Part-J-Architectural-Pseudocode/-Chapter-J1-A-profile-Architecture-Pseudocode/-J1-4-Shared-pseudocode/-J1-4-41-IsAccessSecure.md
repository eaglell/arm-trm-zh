##### ​J1.4.41 IsAccessSecure

##### J1.4.41 IsAccessSecure

<div>

    // IsAccessSecure()
    // ================
    // Returns TRUE when an access is Secure
    func IsAccessSecure(addrdesc : AddressDescriptor) => boolean
    begin
        return addrdesc.paddress.paspace == PAS_Secure;
    end;

</div>
