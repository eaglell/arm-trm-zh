##### ​J1.2.469 ZAslice

##### J1.2.469 ZAslice

<div>

    // ZAslice - accessor
    // ==================
    accessor ZAslice{width}(tile : integer, esize : ESize,
                            vertical : boolean, slice : integer) <=> value : bits(width)
    begin
        getter
            var result : bits(width);
            if vertical then
                result = ZAvslice{width}(tile, esize, slice);
            else
                result = ZAhslice{width}(tile, esize, slice);
            end;
            return result;
        end;
        setter
            if vertical then
                ZAvslice{width}(tile, esize, slice) = value;
            else
                ZAhslice{width}(tile, esize, slice) = value;
            end;
        end;
    end;

</div>
