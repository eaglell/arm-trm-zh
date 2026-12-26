##### ​J1.4.38 IsAccessNonSecure

##### J1.4.38 IsAccessNonSecure

<div>

    // IsAccessNonSecure()
    // ===================
    // Returns TRUE when an access is Non-Secure
    func IsAccessNonSecure(addrdesc : AddressDescriptor) => boolean
    begin
        return addrdesc.paddress.paspace == PAS_NonSecure;
    end;

</div>
