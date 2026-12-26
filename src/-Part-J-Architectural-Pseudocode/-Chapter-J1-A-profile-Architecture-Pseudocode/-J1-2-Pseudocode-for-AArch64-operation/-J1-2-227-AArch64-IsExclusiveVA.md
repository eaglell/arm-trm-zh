##### ​J1.2.227 AArch64_IsExclusiveVA

##### J1.2.227 AArch64_IsExclusiveVA

<div>

    // AArch64_IsExclusiveVA()
    // =======================
    // An optional IMPLEMENTATION DEFINED test for an exclusive access to a virtual
    // address region of size bytes starting at address.
    //
    // It is permitted (but not required) for this function to return FALSE and
    // cause a store exclusive to fail if the virtual address region is not
    // totally included within the region recorded by MarkExclusiveVA().
    //
    // It is always safe to return TRUE which will check the physical address only.
    impdef func AArch64_IsExclusiveVA(address : bits(64),
                                      processorid : integer,
                                      size : integer) => boolean
    begin
        return TRUE;
    end;

</div>
