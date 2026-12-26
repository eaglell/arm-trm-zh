##### ​J1.4.602 GetLoadStoreType

##### J1.4.602 GetLoadStoreType

<div>

    // GetLoadStoreType()
    // ==================
    // Returns the Load/Store Type. Used when a Translation fault,
    // Access flag fault, or Permission fault generates a Data Abort.
    impdef func GetLoadStoreType() => bits(2)
    begin
        return ARBITRARY : bits(2);
    end;

</div>
