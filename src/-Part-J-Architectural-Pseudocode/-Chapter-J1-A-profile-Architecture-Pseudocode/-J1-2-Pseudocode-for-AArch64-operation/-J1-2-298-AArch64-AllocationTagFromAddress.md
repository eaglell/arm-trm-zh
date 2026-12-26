##### ​J1.2.298
AArch64_AllocationTagFromAddress

##### J1.2.298 AArch64_AllocationTagFromAddress

<div>

    // AArch64_AllocationTagFromAddress()
    // ==================================
    // Generate an Allocation Tag from a 64-bit value containing a Logical Address Tag.
    func AArch64_AllocationTagFromAddress(tagged_address : bits(64)) => bits(4)
    begin
        return tagged_address[59:56];
    end;

</div>
