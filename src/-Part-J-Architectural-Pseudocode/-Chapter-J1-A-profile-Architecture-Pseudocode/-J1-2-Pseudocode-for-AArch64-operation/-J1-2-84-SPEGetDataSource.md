##### ​J1.2.84 SPEGetDataSource

##### J1.2.84 SPEGetDataSource

<div>

    // SPEGetDataSource()
    // ==================
    // Returns a tuple indicating the data source for an access passed to SPESampleLoadStore, and
    // whether the data source is valid.
    impdef func SPEGetDataSource(is_load : boolean,
                                 accdesc : AccessDescriptor,
                                 addrdesc : AddressDescriptor) => (boolean, bits(16))
    begin
        return (TRUE, Zeros{16});
    end;

</div>
