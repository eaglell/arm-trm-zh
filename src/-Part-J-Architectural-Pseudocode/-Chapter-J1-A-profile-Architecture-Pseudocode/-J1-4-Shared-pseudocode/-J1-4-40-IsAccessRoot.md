##### ​J1.4.40 IsAccessRoot

##### J1.4.40 IsAccessRoot

<div>

    // IsAccessRoot()
    // ==============
    // Returns TRUE when an access is Root
    func IsAccessRoot(addrdesc : AddressDescriptor) => boolean
    begin
        return addrdesc.paddress.paspace == PAS_Root;
    end;

</div>
