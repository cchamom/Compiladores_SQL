grammar TareaSQL;

start: select ;

select : SELECT campos FROM tablas (joins)? (where)? (groupby)? (orderby)? ;
campo : (ID '.')? ID (AS ID)? ;
campos : (campo (',' campo)*) | '*';
tabla : ID (AS ID)?;
tablas: tabla (',' tabla)*;
join: (INNER | LEFT | RIGHT)? JOIN tabla ON condicion;
joins: join+;
where: WHERE condicion ((AND | OR condicion))?;
groupby: GROUP BY campos(',' campo)*;
orderby: ORDER BY campos((',' campo)* (ASC | DESC));
valor: ID | NUMERO | STRING;
condicion: (valor | campo) OPERADOR (valor | campo);

//reglas lexicas
OPERADOR : '<' | '>' | '<=' | '>=' | '==' | '!=' | '=' ;
FROM: 'FROM' | 'from' ;
SELECT: 'SELECT' | 'select' ;
WHERE: 'WHERE' | 'where' ;
AS: 'AS' | 'as' ;
INNER: 'INNER' | 'inner' ;
JOIN: 'JOIN' | 'join' ;
LEFT: 'LEFT' | 'left' ;
RIGHT: 'RIGHT' | 'right' ;
ORDER: 'ORDER' | 'order';
GROUP: 'GROUP' | 'group';
BY: 'BY' | 'by';
ASC: 'ASC' | 'asc';
DESC: 'DESC' | 'desc';
ON: 'ON' | 'on' ;
AND: 'AND' | 'and' ;
OR: 'OR' | 'or' ;
PUNTO: '.';
PUNTOCOMA: ';';
COMA: ',';
STRING:'\'' ( ~['\r\n] )* '\'' ;
NUMERO: [0-9]+;
ID: [a-zA-Z] [a-zA-Z0-9]* ;
WS: [ \t\r\n]+ -> skip ;
