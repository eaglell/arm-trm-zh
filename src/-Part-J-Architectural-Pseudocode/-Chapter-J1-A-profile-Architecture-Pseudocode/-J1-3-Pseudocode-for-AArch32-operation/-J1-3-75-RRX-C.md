##### ​J1.3.75 RRX_C

##### J1.3.75 RRX_C

<div>

    // RRX_C()
    // =======
    func RRX_C{N}(x : bits(N), carry_in : bit) => (bits(N), bit)
    begin
        let result : bits(N) = carry_in :: x[N-1:1];
        let carry_out : bit = x[0];
        return (result, carry_out);
    end;

</div>
