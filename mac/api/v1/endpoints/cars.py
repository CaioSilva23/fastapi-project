from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from mac.core.deps import get_db
from mac.schemas.car_schema import CarCreate, CarUpdate, CarOut
from mac.db.repositories import car_repository

router = APIRouter()


@router.get("/", response_model=list[CarOut], summary="Listar todos os carros")
def listar(db: Session = Depends(get_db)):
    """
    Lista todos os carros cadastrados.
    """
    return car_repository.get_cars(db)


@router.get("/{car_id}", response_model=CarOut, summary="Obter carro por ID")
def obter(car_id: int, db: Session = Depends(get_db)):
    """
    Obtém um carro específico pelo ID.

    - **car_id**: ID do carro
    """
    car = car_repository.get_car_by_id(db, car_id)
    if not car:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Carro com ID {car_id} não encontrado"
        )
    return car


@router.post(
    "/",
    response_model=CarOut,
    status_code=status.HTTP_201_CREATED,
    summary="Criar novo carro"
)
def criar(car: CarCreate, db: Session = Depends(get_db)):
    """
    Cria um novo carro.

    - **brand**: Marca do carro
    - **model**: Modelo do carro
    - **year**: Ano de fabricação
    - **price**: Preço do carro
    """
    return car_repository.create_car(db, car)


@router.put("/{car_id}", response_model=CarOut, summary="Atualizar carro")
def atualizar(car_id: int, car: CarUpdate, db: Session = Depends(get_db)):
    """
    Atualiza um carro existente.

    - **car_id**: ID do carro
    - **brand**: Nova marca (opcional)
    - **model**: Novo modelo (opcional)
    - **year**: Novo ano (opcional)
    - **price**: Novo preço (opcional)
    """
    updated = car_repository.update_car(db, car_id, car)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Carro com ID {car_id} não encontrado"
        )
    return updated


@router.delete(
    "/{car_id}",
    response_model=CarOut,
    summary="Deletar carro"
)
def deletar(car_id: int, db: Session = Depends(get_db)):
    """
    Deleta um carro.

    - **car_id**: ID do carro a ser deletado
    """
    deleted = car_repository.delete_car(db, car_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Carro com ID {car_id} não encontrado"
        )
    return deleted

