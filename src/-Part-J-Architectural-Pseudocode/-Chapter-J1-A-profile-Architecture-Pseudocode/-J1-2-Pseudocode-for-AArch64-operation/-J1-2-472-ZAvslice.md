##### ​J1.2.472 ZAvslice

##### J1.2.472 ZAvslice

<div>

    // ZAvslice - accessor
    // ===================
    accessor ZAvslice{width}(tile : integer, esize : ESize, slice : integer) <=> value : bits(width)
    begin
        getter
            let slices : integer = CurrentSVL() DIV esize;
            var result : bits(width);
            for s = 0 to slices-1 do
                let hslice : bits(width) = ZAhslice{width}(tile, esize, s);
                result[(s * esize) +: esize] = hslice[(slice * esize) +: esize];
            end;
            return result;
        end;
        setter
            let slices : integer = CurrentSVL() DIV esize;
            for s = 0 to slices-1 do
                var hslice : bits(width) = ZAhslice{width}(tile, esize, s);
                hslice[(slice * esize) +: esize] = value[(s * esize) +: esize];
                ZAhslice{width}(tile, esize, s) = hslice;
            end;
        end;
    end;

</div>
