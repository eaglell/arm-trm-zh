##### ​J1.2.69 SPEBufferIsFull

##### J1.2.69 SPEBufferIsFull

<div>

    // SPEBufferIsFull()
    // =================
    // Return true if another full size sample record would not fit in the
    // profiling buffer.
    func SPEBufferIsFull() => boolean
    begin
        let write_pointer_limit : integer   = UInt(PMBLIMITR_EL1().LIMIT::Zeros{12});
        let current_write_pointer : integer = UInt(PMBPTR_EL1());
        let record_max_size : integer       = 1 << UInt(PMSIDR_EL1().MaxSize);
        return current_write_pointer > (write_pointer_limit - record_max_size);
    end;

</div>
