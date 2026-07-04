from fastapi import APIRouter

from fastapi import UploadFile

router = APIRouter()


@router.post("/upload")

async def upload(

    file: UploadFile

):

    path=f"data/{file.filename}"

    with open(path,"wb") as f:

        f.write(

            await file.read()

        )

    return {

        "filename":file.filename

    }