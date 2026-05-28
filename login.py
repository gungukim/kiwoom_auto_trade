import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QAxContainer import QAxWidget
from PyQt5.QtCore import QEventLoop


class KiwoomLogin:
    def __init__(self) -> None:
        self.app = QApplication(sys.argv)
        self.ocx = QAxWidget("KHOPENAPI.KHOpenAPICtrl.1")
        self.login_loop = QEventLoop()

        self.ocx.OnEventConnect.connect(self.on_event_connect)

    def login(self) -> None:
        print("키움 OpenAPI+ 로그인 요청 중...")
        self.ocx.dynamicCall("CommConnect()")
        self.login_loop.exec_()

    def on_event_connect(self, err_code: int) -> None:
        if err_code == 0:
            print("로그인 성공")
            self.print_accounts()
        else:
            print(f"로그인 실패 (에러코드: {err_code})")
        self.login_loop.exit()
        self.app.quit()

    def print_accounts(self) -> None:
        accounts = self.ocx.dynamicCall("GetLoginInfo(QString)", "ACCNO")
        if not accounts:
            print("계좌번호를 가져오지 못했습니다.")
            return

        account_list = [acc for acc in accounts.rstrip(";").split(";") if acc]
        print("보유 계좌번호:")
        for account in account_list:
            print(f"- {account}")

    def run(self) -> None:
        self.login()
        self.app.exec_()


if __name__ == "__main__":
    KiwoomLogin().run()
